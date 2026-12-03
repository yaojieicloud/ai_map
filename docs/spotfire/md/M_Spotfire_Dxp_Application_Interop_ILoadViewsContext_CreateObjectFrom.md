# ILoadViewsContextCreateObjectFrom Method

| ILoadViewsContextCreateObjectFrom Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates and returns an object of the specified type, in the assembly specified 

            bycodeBase.

            The type must

            derive from[AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)and have a public

            constructor that takes the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)as an argument.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
Object CreateObjectFrom( string typeName, string codeBase )
```

##### Parameters
typeNameType:SystemStringThe typename.codeBaseType:SystemStringThe codebase.
##### Return Value
Type:ObjectThe created object.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ILoadViewsContext Interface](T_Spotfire_Dxp_Application_Interop_ILoadViewsContext.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)