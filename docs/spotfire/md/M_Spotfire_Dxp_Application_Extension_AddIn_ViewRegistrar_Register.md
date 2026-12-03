# AddInViewRegistrarRegister Method

| AddInViewRegistrarRegister Method | Spotfire 15.1 API Reference |
| --- | --- |
Registers a View type for a Model Object type. TheviewBaseTypeandmodelTypetogether will uniquely identify theviewTypein the registry.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInViewRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_ViewRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)