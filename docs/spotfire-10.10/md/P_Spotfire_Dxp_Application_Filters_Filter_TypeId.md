# FilterTypeId Property

| FilterTypeId Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the type identifier for the filter.

            By setting this property, the filter is converted to the specified type.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public TypeIdentifier TypeId { get; set; }
```

##### Property Value
Type:[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md), which should be one of the[FilterTypeIdentifiers](T_Spotfire_Dxp_Application_Filters_FilterTypeIdentifiers.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If set tonull. |
| ArgumentException | If set to an invalid filter type identifier. |

## Examples

---
To change the filter into a checkbox filter, use the following:C#
```csharp
Filter filter; filter.TypeId = FilterTypeIdentifiers.CheckBoxFilter; CheckBoxFilter checkBoxFilter = filter.As<CheckBoxFilter>();
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)[Spotfire.Dxp.Application.FiltersFilterTypeIdentifiers](T_Spotfire_Dxp_Application_Filters_FilterTypeIdentifiers.md)