# ProgressExecuteSubtask Method (String)

| ProgressExecuteSubtask Method (String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Marks the start of a new subtask.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)ExecuteSubtask Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)