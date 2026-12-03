# ColumnFilterHasPropertyValue Method

| ColumnFilterHasPropertyValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks if there is a valid value for a specified property.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public override bool HasPropertyValue( string propertyName )
```

##### Parameters
propertyNameType:SystemStringThe property name, case insensitive.
##### Return Value
Type:Booleantrueif the property has a valid value and is notnull; otherwise,false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnFilter Class](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)