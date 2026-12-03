# FilterTypeId Property

| FilterTypeId Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the type identifier for the filter.

            By setting this property, the filter is converted to the specified type.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)[Spotfire.Dxp.Application.FiltersFilterTypeIdentifiers](T_Spotfire_Dxp_Application_Filters_FilterTypeIdentifiers.md)