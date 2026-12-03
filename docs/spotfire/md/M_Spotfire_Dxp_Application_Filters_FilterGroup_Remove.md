# FilterGroupRemove Method

| FilterGroupRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the[FilterHandle](T_Spotfire_Dxp_Application_Filters_FilterHandle.md)for the specified[Filter](T_Spotfire_Dxp_Application_Filters_Filter.md)from this group. If the filter is not 

            a member of this group, calling this method will not have any effect.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Remove( Filter filter )
```

##### Parameters
filterType:[Spotfire.Dxp.Application.FiltersFilter](T_Spotfire_Dxp_Application_Filters_Filter.md)The filter to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | filterisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterGroup Class](T_Spotfire_Dxp_Application_Filters_FilterGroup.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)