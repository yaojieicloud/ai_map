# ProgressExecuteSubtask Method (String, ProgressOperation)

| ProgressExecuteSubtask Method (String, ProgressOperation) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Starts a new continuous subtask, that is, a subtask in 

            which the extent of the operation is either not known or not of 

            interest.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)ExecuteSubtask Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)