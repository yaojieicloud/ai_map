# LibraryItemMetadataSettingsSetProperty Method

| LibraryItemMetadataSettingsSetProperty Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a custom property that shall be set on the library item. The property value will be updated 

            if it is already set on the library item.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetProperty( string propertyName, params string[] values )
```

##### Parameters
propertyNameType:SystemStringThe name of the custom property that should be set.valuesType:SystemStringThe values that shall be associated with the custom property.
## Remarks

---
Custom properties in the Library must have the same form as DataProperties. That is, they

            must have a prefix followed by a dot and then a name. The prefix "Spotfire"

            is reserved and such properties cannot be explicitly set through the API.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)