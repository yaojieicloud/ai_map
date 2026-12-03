# ProgressServiceExecuteWithProgress Method

| ProgressServiceExecuteWithProgress Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a newProgressobject and executes the given 

             top-leveloperationin the context of that

             progress.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ExecuteWithProgress( string title, string description, ProgressOperation operation )
```

##### Parameters
titleType:SystemStringA user-friendly title for the progress. 

             The title will be shown as the title of the progress. 

             The title may not benull.descriptionType:SystemStringA user-friendly description of what the operation performs. 

             The description is shown in the first line of the progress.

             The description may not benull.operationType:[Spotfire.Dxp.Framework.ApplicationModelProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md)The operation to run while the progress is active.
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
Theoperationand all of its sub tasks might be run in a

             worker thread depending on which type of application (Professional, Web Player)

             that hosts the current TIBCO Spotfire instance.

             

             Any dialogs that need to be shown during theoperationshall

             be prompted using the[PromptService](T_Spotfire_Dxp_Framework_ApplicationModel_PromptService.md). The PromptService requires

             the dialog to be modal.
Note that a call to this method is synchronous, that is, the call will not return until the operation and all of its sub tasks have finished, or if the user cancels the operation, or if an unhandled exception causes the operation to be canceled.

The created Progress object is available through the static property CurrentProgress.

This method may be called on a background thread created by the threading framework in which case a background progress will be created.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ProgressService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)