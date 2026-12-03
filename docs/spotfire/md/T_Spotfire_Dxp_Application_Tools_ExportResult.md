# ExportResult Class

| ExportResult Class | Spotfire 15.1 API Reference |
| --- | --- |
A container with the parts representing the result of an export tool.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ToolsExportResultNamespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class ExportResult : IEnumerable<ExportResultPart>, IEnumerable, IDisposable
```

The ExportResult type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanFrameworkHandleResult](P_Spotfire_Dxp_Application_Tools_ExportResult_CanFrameworkHandleResult.md) | Gets a value indicating whether the framework can handle the result from the tool. |
|   | [Count](P_Spotfire_Dxp_Application_Tools_ExportResult_Count.md) | Gets the number of parts. |
|   | [MainPart](P_Spotfire_Dxp_Application_Tools_ExportResult_MainPart.md) | Gets or sets the main part. That is the part which will first be considered by the framework when it is delegated to handle the export result. |
|   | [ShouldFrameworkHandleResult](P_Spotfire_Dxp_Application_Tools_ExportResult_ShouldFrameworkHandleResult.md) | Gets or sets a value indicating whether the framework should handle the result from the tool. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddPart(ContentType)](M_Spotfire_Dxp_Application_Tools_ExportResult_AddPart.md) | Adds a new part to the result. |
|   | [AddPart(String)](M_Spotfire_Dxp_Application_Tools_ExportResult_AddPart_1.md) | Adds a new part to the result. |
|   | [AddPart(String, ContentType)](M_Spotfire_Dxp_Application_Tools_ExportResult_AddPart_2.md) | Adds a new part to the result. |
|   | [Dispose](M_Spotfire_Dxp_Application_Tools_ExportResult_Dispose.md) | Performs application-defined tasks associated with freeing, releasing, or resetting unmanaged resources. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Finalize](M_Spotfire_Dxp_Application_Tools_ExportResult_Finalize.md) | Finalizes an instance of the ExportResult class.(OverridesObjectFinalize.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Tools_ExportResult_GetEnumerator.md) | Gets an enumerator that iterates through the parts. |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Save](M_Spotfire_Dxp_Application_Tools_ExportResult_Save.md) | Saves the contents to the specified directory path. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetPart](M_Spotfire_Dxp_Application_Tools_ExportResult_TryGetPart.md) | Tries to get the part with the specified path. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Tools_ExportResult_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)