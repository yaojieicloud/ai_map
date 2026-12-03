# Spotfire.Dxp.Application.Tools Namespace

| Spotfire.Dxp.Application.Tools Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Toolsnamespace contains classes used in various tool contexts.
The classes are normally instantiated from within the tools, and provide information for the current context that the tool is operating in.

The normal way of interacting with these classes is to provide them as the context for a custom tool: Copypublic sealed class MyTablePlotCellTool : CustomTool<TablePlotCellContext> { }AddLanguageTabSet("ID0EAAAABA");

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [CopyCellValueContext](T_Spotfire_Dxp_Application_Tools_CopyCellValueContext.md) | Represents a tool context class for cell values, which contain a cell value, its DataType and its ContentType. Custom tools using this class is used when a value is to be copied, i.e. on the "Copy Cell" submenu in the table plot. |
|   | [ExportResult](T_Spotfire_Dxp_Application_Tools_ExportResult.md) | A container with the parts representing the result of an export tool. |
|   | [ExportResultPart](T_Spotfire_Dxp_Application_Tools_ExportResultPart.md) | A part in an export result. |
|   | [ExportTool](T_Spotfire_Dxp_Application_Tools_ExportTool.md) | This is the base class for creating export tools. It provides the ability to package export results and to perform asynchronous prompting. An export tool always operates with the Document as context. |
|   | [ExportToolT](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md) | This is the base class for creating export tools. It provides the ability to package export results and to perform asynchronous prompting. |
|   | [MapChartCoordinatesContext](T_Spotfire_Dxp_Application_Tools_MapChartCoordinatesContext.md) | Represents a tool context class for the MapChart, which contains information about the geographic coordinates for the location a right click has been made on the map chart. |
|   | [TablePlotCellContext](T_Spotfire_Dxp_Application_Tools_TablePlotCellContext.md) | Represents a tool context class for the TablePlot, which contains information about which row and column in the plot's data table the tool is being launched for. |
|   | [TablePlotColumnContext](T_Spotfire_Dxp_Application_Tools_TablePlotColumnContext.md) | Represents a tool context class for the TablePlot, which contains information about which column in the plot's data table the tool is being launched for. |
|   | [ToolContextAttribute](T_Spotfire_Dxp_Application_Tools_ToolContextAttribute.md) | Use this attribute to mark a class in order to enable tools to use it as their context. |
