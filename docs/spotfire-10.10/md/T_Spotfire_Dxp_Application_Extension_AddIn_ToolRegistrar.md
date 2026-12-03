# AddInToolRegistrar Class

| AddInToolRegistrar Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is used when overriding the[RegisterTools(AddInToolRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterTools.md)method

            to register new tools.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInToolRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class ToolRegistrar
```

The AddInToolRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Register(CustomExportTool)](M_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar_Register.md) | Registers a new export tool. |
|   | [RegisterTContext(CustomShareToolTContext)](M_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar_Register__1.md) | Registers a new custom share tool. |
|   | [RegisterTContext(CustomToolTContext)](M_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar_Register__1_1.md) | Registers a new tool. |
|   | [RegisterTContext(CustomToolTContext, CustomMenuGroup)](M_Spotfire_Dxp_Application_Extension_AddIn_ToolRegistrar_Register__1_2.md) | Registers a new tool in the specified menu group. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)