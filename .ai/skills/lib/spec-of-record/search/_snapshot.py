"""Search service protocol and time limits shared by clients and workers."""


# ---------------------------------------------------------------------------------------------------------------------
# The process serving the project's searches, and the SDK every searcher reaches it by

IDLE = 15 * 60      # seconds after its last search before a serving process ends
VERSION = "v1"      # the version of the service a searcher requests, the first part of every path of a search
TRIES = 5           # processes lost while running one search before it stops and says why
STARTS = 3          # starts that never serve before a search stops and says why
READY = 60          # seconds a started process has to come to be ready; past them it ends itself, its start never serving
LIVE = 10           # seconds a liveness check may go unanswered before its silence is weighed
KEEP = 60           # seconds a finished or withdrawn search's status is kept while its searcher has not deleted it
STAND = 60          # seconds a dispose gives the running search to finish before it ends the process outright
RUN = 3600          # seconds a search may run before its process is ended outright
POLL = 5            # the most seconds a poll of a status asks the process to wait for the search to end

# the bounds a test may shorten, which the SDK hands each process it starts
BOUNDS = ("IDLE", "TRIES", "STARTS", "READY", "LIVE", "KEEP", "STAND", "RUN", "POLL")
