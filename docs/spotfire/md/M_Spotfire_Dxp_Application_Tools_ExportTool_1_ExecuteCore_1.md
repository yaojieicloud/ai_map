# ExportToolTExecuteCore Method (T, ExportResult)

| ExportToolTExecuteCore Method (T, ExportResult) | Spotfire 15.1 API Reference |
| --- | --- |
Implement this method to perform tool specific logic.

            This method will always be executed as a top-level progress operation.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract IEnumerable<Object> ExecuteCore( T context, ExportResult result )
```

##### Parameters
contextType:[T](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)The document node used as context.resultType:[Spotfire.Dxp.Application.ToolsExportResult](T_Spotfire_Dxp_Application_Tools_ExportResult.md)The result container.
##### Return Value
Type:IEnumerableObjectAn enumerable of prompt models that should be prompted on.
## Examples

---
To report progress in this method; perform the job inside a subtask.C#
```csharp
using (ProgressService.CurrentProgress.BeginSubtask( "Performing export", stepCount, "Step {0} of {1}")) { // Perform subtask for (int i = 0; i < stepCount; i++) { // Do something // ... ProgressService.CurrentProgress.TryReportProgress(); ProgressService.CurrentProgress.CheckCancel(); } }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ExportToolT Class](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)