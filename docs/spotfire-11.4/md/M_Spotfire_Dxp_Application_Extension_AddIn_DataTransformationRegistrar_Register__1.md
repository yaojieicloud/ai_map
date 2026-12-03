# AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier)

| AddInDataTransformationRegistrarRegisterT Method (CustomTypeIdentifier) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new data transformation.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Register<T>( CustomTypeIdentifier typeId ) where T : new(), CustomDataTransformation
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data transformation type identifier.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInDataTransformationRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_DataTransformationRegistrar.md)Register Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)