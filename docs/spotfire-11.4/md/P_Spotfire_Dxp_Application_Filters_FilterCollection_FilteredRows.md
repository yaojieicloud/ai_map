# FilterCollectionFilteredRows Property

| FilterCollectionFilteredRows Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the filtered rows.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterCollection Class](T_Spotfire_Dxp_Application_Filters_FilterCollection.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)