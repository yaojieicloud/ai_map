# TablePlotCellContext Class

| TablePlotCellContext Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a tool context class for the[TablePlot](P_Spotfire_Dxp_Application_Tools_TablePlotCellContext_TablePlot.md), which

            contains information about which row and column in the plot's data table

            the tool is being launched for.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ToolsTablePlotCellContextNamespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)[Spotfire.Dxp.Application.ExtensionCustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.Application.ToolsTablePlotColumnContext](T_Spotfire_Dxp_Application_Tools_TablePlotColumnContext.md)[Spotfire.Dxp.Application.ToolsCopyCellValueContext](T_Spotfire_Dxp_Application_Tools_CopyCellValueContext.md)