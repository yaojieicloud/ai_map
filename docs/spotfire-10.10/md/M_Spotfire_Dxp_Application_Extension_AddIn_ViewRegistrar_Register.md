# AddInViewRegistrarRegister Method

| AddInViewRegistrarRegister Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Registers a View type for a Model Object type. TheviewBaseTypeandmodelTypetogether will uniquely identify theviewTypein the registry.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Register( Type viewBaseType, Type modelType, Type viewType )
```

##### Parameters
viewBaseTypeType:SystemTypeBase type or interface for theviewType.modelTypeType:SystemTypeThe Model object type.viewTypeType:SystemTypeThe View type. Must be assignable toviewBaseType.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the combination has already been registered. |
| ArgumentException | IfviewTypeis not assignable toviewBaseTypeor if any argument is null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInViewRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)