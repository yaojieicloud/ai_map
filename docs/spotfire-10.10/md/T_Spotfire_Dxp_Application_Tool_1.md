# ToolTContext Class

| ToolTContext Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This is a generic base class for tools.

            This class cannot be extended directly, instead refer to[CustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md),
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.ApplicationTool](T_Spotfire_Dxp_Application_Tool.md)Spotfire.Dxp.ApplicationToolTContext[Spotfire.Dxp.Application.ExtensionCustomToolTContext](T_Spotfire_Dxp_Application_Extension_CustomTool_1.md)[Spotfire.Dxp.ApplicationShareToolTContext](T_Spotfire_Dxp_Application_ShareTool_1.md)[Spotfire.Dxp.Application.ToolsExportToolT](T_Spotfire_Dxp_Application_Tools_ExportTool_1.md)Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class Tool<TContext> : Tool where TContext : class
```

##### Type Parameters
TContextThe type that this tool operates on, that is, the context of the tool.
The ToolTContext type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Execute](M_Spotfire_Dxp_Application_Tool_1_Execute.md) | Executes the tool for the specified context. If IsEnabled(TContext) returns false, this method does nothing. |
|   | [ExecuteAndPrompt](M_Spotfire_Dxp_Application_Tool_1_ExecuteAndPrompt.md) | Executes the tool for the specified context. If IsEnabled(TContext) returns false, this method does nothing. |
|   | [ExecuteAndPromptCore](M_Spotfire_Dxp_Application_Tool_1_ExecuteAndPromptCore.md) | Implement this method to perform tool-specific logic. |
|   | [ExecuteCore](M_Spotfire_Dxp_Application_Tool_1_ExecuteCore.md) | Implement this method to perform tool-specific logic. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetSupportsPromptingCore](M_Spotfire_Dxp_Application_Tool_1_GetSupportsPromptingCore.md) | Override this method to return a value indicating whether this tool supports the ExecuteAndPrompt method which enables asynchronous prompting e.g. on the Web Player. |
|   | [GetToolbarIdCore](M_Spotfire_Dxp_Application_Tool_GetToolbarIdCore.md) | Gets the identifier used by the custom toolbar. This is the string that you add to the ToolbarShortcuts preference if you want your tool to be visible in the toolbar. The default value is the name of the type. Override this method if you want to provide your own identifier string.(Inherited from[Tool](T_Spotfire_Dxp_Application_Tool.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsEnabled](M_Spotfire_Dxp_Application_Tool_1_IsEnabled.md) | Gets whether or not the tool is enabled for the specified context. If context is null or not of the type specified by ContextType, false is always returned. |
|   | [IsEnabledCore](M_Spotfire_Dxp_Application_Tool_1_IsEnabledCore.md) | Override this method to control when the tool is enabled. |
|   | [IsVisibleCore](M_Spotfire_Dxp_Application_Tool_1_IsVisibleCore.md) | Gets whether or not the tool should be visible in the application given its context. Hiding a tool will remove it from the user interface of its context and prevent usage. Override with a custom implementation to control when the tool is visible. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)