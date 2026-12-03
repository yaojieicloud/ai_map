# ILoadViewsContextCreateObject Method

| ILoadViewsContextCreateObject Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates and returns an object of the specified assembly qualified type. 

            The type must

            derive from[AnalysisApplicationComView](T_Spotfire_Dxp_Application_Interop_AnalysisApplicationComView.md)and have a public

            constructor that takes the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)as an argument.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
Object CreateObject( string assemblyQualifiedTypeName )
```

##### Parameters
assemblyQualifiedTypeNameType:SystemStringThe assembly qualified type name of 

            the object to create.
##### Return Value
Type:ObjectThe created object.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ILoadViewsContext Interface](T_Spotfire_Dxp_Application_Interop_ILoadViewsContext.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)