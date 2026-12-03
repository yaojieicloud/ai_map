# LibraryItemPropertyCollectionTryGetProperty Method

| LibraryItemPropertyCollectionTryGetProperty Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the property with the specified name.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[LibraryItemPropertyCollection Class](T_Spotfire_Dxp_Framework_Library_LibraryItemPropertyCollection.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)