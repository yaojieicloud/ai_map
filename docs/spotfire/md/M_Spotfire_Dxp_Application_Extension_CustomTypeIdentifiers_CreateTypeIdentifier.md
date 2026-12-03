# CustomTypeIdentifiersCreateTypeIdentifier Method (String, String, String)

| CustomTypeIdentifiersCreateTypeIdentifier Method (String, String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new custom type identifier.

            The identifier must have a uniquenameon the form "MyCompany.MyComponent".

            Furthermore, it should have adisplayNamethat is a localized human readable name of the type.

            The description should describe what the type is for, and how to get it when it is missing.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomTypeIdentifiers Class](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifiers.md)CreateTypeIdentifier Overload[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)