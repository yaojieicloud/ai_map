# AddInViewRegistrar Class

| AddInViewRegistrar Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used when overriding the[RegisterViews(AddInViewRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterViews.md)method

            to register new views (e.g. a visualization Control).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInViewRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class ViewRegistrar
```

The AddInViewRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Register](M_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar_Register.md) | Registers a View type for a Model Object type. The viewBaseType and modelType together will uniquely identify the viewType in the registry. |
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