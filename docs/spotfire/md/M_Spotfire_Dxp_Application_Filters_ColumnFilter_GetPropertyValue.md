# ColumnFilterGetPropertyValue Method

| ColumnFilterGetPropertyValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the value of a specified property.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public override Object GetPropertyValue( string propertyName )
```

##### Parameters
propertyNameType:SystemStringThe property name, case insensitive.
##### Return Value
Type:ObjectThe property value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If there is no property with the specified name. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnFilter Class](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)