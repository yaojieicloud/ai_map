# TablePlotCellContext Class

| TablePlotCellContext Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a tool context class for the[TablePlot](P_Spotfire_Dxp_Application_Tools_TablePlotCellContext_TablePlot.md), which

            contains information about which row and column in the plot's data table

            the tool is being launched for.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ToolsTablePlotCellContextNamespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ToolContextAttribute] public sealed class TablePlotCellContext
```

The TablePlotCellContext type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataValue](P_Spotfire_Dxp_Application_Tools_TablePlotCellContext_DataValue.md) | Gets the data value from the context cell. |
|   | [TableColumn](P_Spotfire_Dxp_Application_Tools_TablePlotCellContext_TableColumn.md) | Gets the table column in in which the cell is located. |
|   | [TablePlot](P_Spotfire_Dxp_Application_Tools_TablePlotCellContext_TablePlot.md) | Gets the TablePlot that the context is valid for. |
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
[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)[Spotfire.Dxp.Application.ExtensionCustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.Application.ToolsTablePlotColumnContext](T_Spotfire_Dxp_Application_Tools_TablePlotColumnContext.md)[Spotfire.Dxp.Application.ToolsCopyCellValueContext](T_Spotfire_Dxp_Application_Tools_CopyCellValueContext.md)