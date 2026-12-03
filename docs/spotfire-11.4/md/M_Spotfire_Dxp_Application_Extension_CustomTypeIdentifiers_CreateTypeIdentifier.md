# CustomTypeIdentifiersCreateTypeIdentifier Method

| CustomTypeIdentifiersCreateTypeIdentifier Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new custom type identifier.

            The identifier must have a uniquenameon the form "MyCompany.MyComponent".

            Furthermore, it should have adisplayNamethat is a localized human readable name of the type.

            The description should describe what the type is for, and how to get it when it is missing.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected static CustomTypeIdentifier CreateTypeIdentifier( string name, string displayName, string description )
```

##### Parameters
nameType:SystemStringThe unique name of the type identifier.displayNameType:SystemStringHuman readable name.descriptionType:SystemStringThe description.
##### Return Value
Type:[CustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)A[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)instance.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomTypeIdentifiers Class](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)