# ProgressServiceExecuteWithProgressOrSubtask Method

| ProgressServiceExecuteWithProgressOrSubtask Method | Spotfire 15.1 API Reference |
| --- | --- |
Either creates a newProgressobject and executes the given 

             top-leveloperationin the context of that

             progress or creates a new subtask if a progress is already running.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteWithProgressOrSubtask( string title, string description, ProgressOperation operation, bool allowInTransaction = false )
```

##### Parameters
titleType:SystemStringA user-friendly title for the progress. 

             The title will be shown as the title of the progress. 

             The title cannot benull.descriptionType:SystemStringA user-friendly description of what the operation performs. 

             The description is shown in the first line of the progress.

             The description cannot benull.operationType:[Spotfire.Dxp.Framework.ApplicationModelProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md)The operation to run while the progress is active.allowInTransaction(Optional)Type:SystemBoolean
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If eithertitledescription, oroperationisnull. |
| [ProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md) | If an ProgressCanceledException is thrown by the operation. This occurs when the user cancels the operation using the progress dialog. |
| TargetInvocationException | If any other (unhandled) exception is thrown by the operation. |
| InvalidOperationException | If a transaction on the document is in progress. |
| InvalidOperationException | If a nested call to ExecuteWithProgress is being made. |

## Remarks

---
Theoperationand all of its sub-tasks might be run in a 

             worker thread depending on which type of application (Professional, Web Player) 

             that hosts the current Spotfire instance.

             Any dialogs that need to be shown during theoperationshall 

             be prompted using the[PromptService](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md). The PromptService requires 

             the dialog to be modal.

             Specifies whether a new progress operation will 

             be allowed to start within a transaction. The default value for this parameter

             isfalse.
Note that a call to this method is synchronous, that is, the call will not return until the operation and all of its sub-tasks have finished, or if the user cancels the operation, or if an unhandled exception causes the operation to be canceled.

The created Progress object is available through the static property CurrentProgress.

This method may be called on a background thread created by the threading framework in which case a background progress will be created.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7
## See Also

---

##### Reference
[ProgressService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)