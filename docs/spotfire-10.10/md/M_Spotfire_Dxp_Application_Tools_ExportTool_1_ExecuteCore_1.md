# ExportToolTExecuteCore Method (T, ExportResult)

| ExportToolTExecuteCore Method (T, ExportResult) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Implement this method to perform tool specific logic.

            This method will always be executed as a top-level progress operation.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ExportToolT Class](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)