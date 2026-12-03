# LibraryItemPropertyCollectionTryGetProperty Method

| LibraryItemPropertyCollectionTryGetProperty Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the property with the specified name.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetProperty( string name, out LibraryItemProperty property )
```

##### Parameters
nameType:SystemStringThe name of the property to get.propertyType:[Spotfire.Dxp.Framework.LibraryLibraryItemProperty](T_Spotfire_Dxp_Framework_Library_LibraryItemProperty.md)Will be assigned the property with the specified 

            name, ornullif no such property exists.
##### Return Value
Type:Booleantrueif a property with the specified name was found.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryItemPropertyCollection Class](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)