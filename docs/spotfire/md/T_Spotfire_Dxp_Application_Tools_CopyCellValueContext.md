# CopyCellValueContext Class

| CopyCellValueContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a tool context class for cell values, which

            contain a cell value, its[DataType](P_Spotfire_Dxp_Application_Tools_CopyCellValueContext_DataType.md)and its ContentType.

            Custom tools using this class is used when a value is to be copied, i.e. on

            the "Copy Cell" submenu in the table plot.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ToolsCopyCellValueContextNamespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ToolContextAttribute] public sealed class CopyCellValueContext
```

The CopyCellValueContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ContentType](P_Spotfire_Dxp_Application_Tools_CopyCellValueContext_ContentType.md) | Gets the ContentType for the value, null if not available. |
|   | [DataType](P_Spotfire_Dxp_Application_Tools_CopyCellValueContext_DataType.md) | Gets the type of the value in this CopyCellValueContext. |
|   | [DataValue](P_Spotfire_Dxp_Application_Tools_CopyCellValueContext_DataValue.md) | Gets the value for which this context is valid. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)[Spotfire.Dxp.Application.ExtensionCustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.Application.ToolsTablePlotCellContext](T_Spotfire_Dxp_Application_Tools_TablePlotCellContext.md)[Spotfire.Dxp.Application.ToolsTablePlotColumnContext](T_Spotfire_Dxp_Application_Tools_TablePlotColumnContext.md)