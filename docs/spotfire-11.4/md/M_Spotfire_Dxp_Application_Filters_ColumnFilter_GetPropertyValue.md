# ColumnFilterGetPropertyValue Method

| ColumnFilterGetPropertyValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the value of a specified property.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColumnFilter Class](T_Spotfire_Dxp_Application_Filters_ColumnFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)