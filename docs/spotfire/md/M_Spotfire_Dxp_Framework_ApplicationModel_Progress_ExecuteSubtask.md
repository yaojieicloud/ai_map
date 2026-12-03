# ProgressExecuteSubtask Method (String)

| ProgressExecuteSubtask Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Marks the start of a new subtask.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteSubtask( string title )
```

##### Parameters
titleType:SystemStringA user-friendly representation of what the sub

            task performs. May not be null.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Iftitleisnull. |

## Remarks

---
Use this method when you wish

            to inline the code of the subtask in the code of its parent 

            (being another subtask or a top-level operation).
The extent of a subtask created through a call to this method is from the point of the method call to a point where either a new subtask is created through a call to this method or the parent subtask ends.

## Examples

---
Use this method as follows:C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", delegate { // Do some work // ... ProgressService.CurrentProgress.CheckCancel(); // Mark the start of a new subtask, but inline the code ProgressService.CurrentProgress.ExecuteSubtask("Doing this"); // Do more work // ... ProgressService.CurrentProgress.CheckCancel(); ProgressService.CurrentProgress.ExecuteSubtask("Doing that"); // Do more work // ... ProgressService.CurrentProgress.CheckCancel(); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)ExecuteSubtask Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)