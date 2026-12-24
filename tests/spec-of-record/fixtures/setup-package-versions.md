## Test Fixtures

**Records:**
  - **Fixture:** workspace-package-series \
    **Holds:** the package names and synthetic release series read by the workspace check, with fastembed on series 99.42, the other packages on 99.41, and Python on the series the test gives in place of `{python}` \
    **Snippet:**

      ```markdown
      ## External References

      **Records:**
        - **Name:** @mermaid-js/mermaid-cli \
          **Version:** 99.41

        - **Name:** fastembed \
          **Version:** 99.42

        - **Name:** markdown-it-py \
          **Version:** 99.41

        - **Name:** numpy \
          **Version:** 99.41

        - **Name:** pytest \
          **Version:** 99.41

        - **Name:** Python \
          **Version:** {python}

        - **Name:** sqlite-vec \
          **Version:** 99.41

        - **Name:** tree-sitter \
          **Version:** 99.41

        - **Name:** tree-sitter-language-pack \
          **Version:** 99.41

        - **Name:** uniseg \
          **Version:** 99.41
      ```
