# FilterCollectionFilteredRows Property

| FilterCollectionFilteredRows Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the filtered rows.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IndexSet FilteredRows { get; }
```

##### Property Value
Type:[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)The filtered rows.
## Remarks

---
The returned[IndexSet](T_Spotfire_Dxp_Data_IndexSet.md)can be used to read which rows are included and which are filtered out from the filter collection.

            It should not be used to modify the filtered rows since this is a computed property which will change when users modify the setting of any individual filter.

            To filter individual values, instead use the[CheckBoxFilter](T_Spotfire_Dxp_Application_Filters_CheckBoxFilter.md)'s[Check(Object)](M_Spotfire_Dxp_Application_Filters_CheckBoxFilter_Check.md)and[Uncheck(Object)](M_Spotfire_Dxp_Application_Filters_CheckBoxFilter_Uncheck.md)methods.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)