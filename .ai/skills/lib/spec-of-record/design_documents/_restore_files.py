"""Restore files from the copy, which does for a project without version control what reverting through it does."""

import shutil
import sys

import design_evidence
import project_files
import source_text

RESTORED = "specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § Files Restored From the Copy"


# @canon-spec: specs/methodology/working-files/design-document/applying-and-committing.md § Applying and Committing § Files Restored From the Copy
def restore_files(value):
    """--restore-files DESIGN FILE ...: in a project with no last commit, put each file named back as the design's copy
    holds it, and remove each the copy lacks, the design having added it. It refuses where a last commit stands, since
    version control reverts there, where the design keeps no copy, and a file that has not changed or that a
    `user-edit` entry names. Each file is decided before any is written, so a refusal writes nothing; -> 0, 1 where it
    refuses, and 2 for a usage error."""
    if len(value) < 2:
        sys.stderr.write("--restore-files takes a design and each file to restore\n")
        return 2
    design = design_evidence.design_file(value[0])
    if design is None:
        return 2
    root, name = design_evidence.repo_root(), "restore-files " + design.stem
    folder = design_evidence.design_folder(design.resolve()) / design_evidence.APPLYING_COPY
    if design_evidence.last_commit(root) is not None:
        return design_evidence.report(name, [(RESTORED, "the project has a last commit, so version control reverts the files")])
    if not design_evidence.is_kept(folder):
        return design_evidence.report(name, [(RESTORED, "the design keeps no copy to restore from")])
    earlier = design_evidence.Earlier(root, folder=folder)
    changes = {path: status for status, path in earlier.changes()}
    users = design_evidence.logged_places(source_text.read(design), "user-edit")
    paths = sorted({design_evidence.rel_to(v, root) for v in value[1:]})
    problems = []
    for path in paths:
        if path not in changes:
            problems.append((path, "refused: it is no file of the project changed since the copy was kept"))
        elif path in users:
            problems.append((path, "refused: a user-edit entry names it, and restoring it whole would undo the user's edit too"))
    if problems:
        return design_evidence.report(name, problems)
    print("== " + name)
    held = project_files.copied_files(folder)
    for path in paths:
        file = root / path
        if path in held:
            file.parent.mkdir(parents=True, exist_ok=True)
            source_text.audit_read(shutil.copyfile, held[path], file)
            print("%s: restored from the copy" % path)
        else:
            file.unlink()
            # a folder left empty goes too, as version control keeps none
            for parent in file.relative_to(root).parents:
                if parent.parts and not any((root / parent).iterdir()):
                    (root / parent).rmdir()
            print("%s: removed, the design having added it" % path)
    print("%d file%s\n" % (len(paths), "" if len(paths) == 1 else "s"))
    return 0
