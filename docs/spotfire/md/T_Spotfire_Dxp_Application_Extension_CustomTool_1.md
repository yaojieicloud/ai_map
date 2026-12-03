# CustomToolTContext Class

| CustomToolTContext Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is the base class to use when creating a custom tool.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.ApplicationTool](T_Spotfire_Dxp_Application_Tool.md)[Spotfire.Dxp.ApplicationTool](T_Spotfire_Dxp_Application_Tool_1.md)TContextSpotfire.Dxp.Application.ExtensionCustomToolTContextNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CustomTool<TContext> : Tool<TContext> where TContext : class
```

##### Type Parameters
TContextThe type that this tool operates on, that is, the context of the tool.

            Currently, the following types are supported:
AnalysisApplication - Available from the Tools menu

Document - Available from the Tools menu

Page - Available from the context menu for the Page tabs

Any of the built-in visuals (for example ScatterPlot- Available from the context menu for the visual.

The CustomToolTContext type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomToolTContext(String)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor.md) | Initializes a new instance of the CustomToolTContext class. |
|   | [CustomToolTContext(String, LicensedFunction)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor_1.md) | Initializes a new instance of the CustomToolTContext class. |
|   | [CustomToolTContext(String, LicensedFunction, MenuCategory)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor_2.md) | Initializes a new instance of the CustomToolTContext class. |
|   | [CustomToolTContext(String, LicensedFunction, ToolCategory)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor_5.md) | Obsolete.Initializes a new instance of the CustomToolTContext class. |
|   | [CustomToolTContext(String, LicensedFunction, MenuCategory, ExtensionIcon)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor_3.md) | Initializes a new instance of the CustomToolTContext class. |
|   | [CustomToolTContext(String, LicensedFunction, MenuCategory, Image)](M_Spotfire_Dxp_Application_Extension_CustomTool_1__ctor_4.md) | Obsolete.Initializes a new instance of the CustomToolTContext class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AnonymizeInUsageLog](M_Spotfire_Dxp_Application_Extension_CustomTool_1_AnonymizeInUsageLog.md) | Gets a value indicating whether this tool's name should be anonymized in the usage log (default to true). Override this method and return false to disable anonymization. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [Execute](M_Spotfire_Dxp_Application_Tool_1_Execute.md) | Executes the tool for the specified context. If IsEnabled(TContext) returns false, this method does nothing.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [ExecuteAndPrompt](M_Spotfire_Dxp_Application_Tool_1_ExecuteAndPrompt.md) | Executes the tool for the specified context. If IsEnabled(TContext) returns false, this method does nothing.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [ExecuteAndPromptCore](M_Spotfire_Dxp_Application_Tool_1_ExecuteAndPromptCore.md) | Implement this method to perform tool-specific logic.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [ExecuteCore](M_Spotfire_Dxp_Application_Tool_1_ExecuteCore.md) | Implement this method to perform tool-specific logic.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetMenuTextCore](M_Spotfire_Dxp_Application_Extension_CustomTool_1_GetMenuTextCore.md) | Gets the menu text for the tool. Override this method and return a string based on CurrentUICulture in order for the web player user interface to adapt to the localization settings of the web client user. |
|   | [GetSupportsPromptingCore](M_Spotfire_Dxp_Application_Tool_1_GetSupportsPromptingCore.md) | Override this method to return a value indicating whether this tool supports the ExecuteAndPrompt method which enables asynchronous prompting e.g. on the Web Player.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [GetToolbarIdCore](M_Spotfire_Dxp_Application_Tool_GetToolbarIdCore.md) | Gets the identifier used by the custom toolbar. This is the string that you add to the ToolbarShortcuts preference if you want your tool to be visible in the toolbar. The default value is the name of the type. Override this method if you want to provide your own identifier string.(Inherited from[Tool](T_Spotfire_Dxp_Application_Tool.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IsEnabled](M_Spotfire_Dxp_Application_Tool_1_IsEnabled.md) | Gets whether or not the tool is enabled for the specified context. If context is null or not of the type specified by ContextType, false is always returned.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [IsEnabledCore](M_Spotfire_Dxp_Application_Tool_1_IsEnabledCore.md) | Override this method to control when the tool is enabled.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | [IsVisibleCore](M_Spotfire_Dxp_Application_Tool_1_IsVisibleCore.md) | Gets whether or not the tool should be visible in the application given its context. Hiding a tool will remove it from the user interface of its context and prevent usage. Override with a custom implementation to control when the tool is visible.(Inherited from[ToolTContext](T_Spotfire_Dxp_Application_Tool_1.md).) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)