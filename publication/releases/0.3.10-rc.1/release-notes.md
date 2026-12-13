# Release 0.3.10-rc.1

This engineering candidate clarifies the difference between unfinished tasks and the complete saved-task list. The tab now says “Tasks (N unfinished)” and the launcher says “N unfinished task(s)”. Open and In Progress tasks count as unfinished. Completed and Cancelled tasks remain visible. A short summary shows the total saved count and explains which states are unfinished.

A successful empty or fully finished list shows zero unfinished tasks. Loading, failed, malformed or wrong-owner responses keep the numeric count unknown until a valid current response arrives. Existing actor privacy, versioned task-state controls, task confirmation and workflow boundaries remain authoritative. This wording change adds no backend rule or permission change; companion policy remains 1.4.

Nine new component regressions reproduced six failures against the earlier wording. The focused count, recovery, privacy and remote-read suites passed 43 checks. The complete interface passed 214 tests and its strict TypeScript/production build. The isolated backend suite passed 721 tests, with 21 skipped and one warning, in 135.13 test seconds and 137.54 command seconds. Publication rendering also recognises the new candidate while preserving earlier release links; separate regression evidence records that change.

Actual browser proof used a real copied store with 28 records and 2 saved tasks, one Open and one Completed. The UI displayed “Tasks (1 unfinished)”, the total saved count and the definition of unfinished tasks. A 430 by 1000 mobile viewport had no horizontal overflow; keyboard focus reached “Reload saved tasks”. The actual mobile screenshot passed the reported privacy review. No model call or task-state mutation ran, and the 0.3.9 primary remained unchanged.

Source CI with containers and PostgreSQL, exact clean archive installation, publication and independent retrieval have separate versioned evidence. Consult those receipts for their actual outcomes. Browser proof and source tests do not substitute for those release gates.

No local model call, training, real task creation or operational action ran for this increment. Existing model weights, student results, datasets and reserved artwork rights remain unchanged. The running 0.3.9 primary and separate preview remain preserved, with no automatic deployment or promotion of this candidate. Earlier releases, the original specification and all 198 requirement texts/statuses remain unchanged.

Original specification acceptance, stable release and operational acceptance remain false. Site 105 remains at 0.3.8 behind its separately scoped framework security gate; no failed gate is waived.
