# ProgressExecuteSubtask Method (String, ProgressOperation)

| ProgressExecuteSubtask Method (String, ProgressOperation) | Spotfire 15.1 API Reference |
| --- | --- |
Starts a new continuous subtask, that is, a subtask in 

            which the extent of the operation is either not known or not of 

            interest.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteSubtask( string title, ProgressOperation operation )
```

##### Parameters
titleType:SystemStringA user-friendly representation of what the sub

            task performs. May not be null.operationType:[Spotfire.Dxp.Framework.ApplicationModelProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md)The operation to execute. The operation may

            either be defined as an anonymous delegate or a local method wrapped 

            in a[ProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md). This parameter may not be null.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If eithertitleoroperationisnull. |

## Examples

---
Use this method as follows:C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", delegate { // Do some work // ... ProgressService.CurrentProgress.ExecuteSubtask("Sub task", delegate { // Do something // ... ProgressService.CurrentProgress.CheckCancel(); }); // Do more work // ... }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)ExecuteSubtask Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)