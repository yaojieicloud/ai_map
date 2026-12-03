# FilterModified Property

| FilterModified Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Flag indicating whether the filter is modified.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Modified { get; }
```

##### Property Value
Type:Boolean
## Remarks

---
A filter working on in-memory data is considered to be modified if its[filtered rows](P_Spotfire_Dxp_Application_Filters_Filter_FilteredRows.md)IndexSet is not full.

            If the data table is external the filter is considered modified if the user has changed it.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Filter Class](T_Spotfire_Dxp_Application_Filters_Filter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)