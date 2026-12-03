# Tool Class

| Tool Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This is the base class for tools, that is, functionality

            available through the tools menu and on various context menus.

            A tool can be launched by calling its[Execute(TContext)](M_Spotfire_Dxp_Application_Tool_1_Execute.md)method.

            TheContextTypeproperty determines the type of 

            context object the tool expects in the[Execute(TContext)](M_Spotfire_Dxp_Application_Tool_1_Execute.md)method call. 

            For example, a tool with a ContextType of[Page](T_Spotfire_Dxp_Application_Page.md)would expect a page (typically the[ActivePageReference](P_Spotfire_Dxp_Application_Document_ActivePageReference.md)) 

            to be passed to it.
Tools can belong to different categories. The category might affect where the tool is rendered in the TIBCO Spotfire user interface. However, the category and the context of a tool are not interconnected. That is, two different tools may share the same context but have different categories.

Tools are accessed via the Toolbox.

## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.ApplicationTool[Spotfire.Dxp.ApplicationToolTContext](T_Spotfire_Dxp_Application_Tool_1.md)Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class Tool
```

The Tool type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetToolbarIdCore](M_Spotfire_Dxp_Application_Tool_GetToolbarIdCore.md) | Gets the identifier used by the custom toolbar. This is the string that you add to the ToolbarShortcuts preference if you want your tool to be visible in the toolbar. The default value is the name of the type. Override this method if you want to provide your own identifier string. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)