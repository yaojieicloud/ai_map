# LibraryItemMetadataSettingsSetProperty Method

| LibraryItemMetadataSettingsSetProperty Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a custom property that shall be set on the library item. The property value will be updated 

            if it is already set on the library item.Namespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[LibraryItemMetadataSettings Class](T_Spotfire_Dxp_Framework_Library_LibraryItemMetadataSettings.md)[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)