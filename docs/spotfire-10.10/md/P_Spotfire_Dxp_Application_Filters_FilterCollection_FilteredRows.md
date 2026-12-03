# FilterCollectionFilteredRows Property

| FilterCollectionFilteredRows Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the filtered rows.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)