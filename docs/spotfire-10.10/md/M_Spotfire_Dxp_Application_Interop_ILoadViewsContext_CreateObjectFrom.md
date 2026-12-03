# ILoadViewsContextCreateObjectFrom Method

| ILoadViewsContextCreateObjectFrom Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates and returns an object of the specified type, in the assembly specified 

            bycodeBase.

            The type must

            derive from[AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)and have a public

            constructor that takes the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)as an argument.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ILoadViewsContext Interface](T_Spotfire_Dxp_Application_Interop_ILoadViewsContext.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)