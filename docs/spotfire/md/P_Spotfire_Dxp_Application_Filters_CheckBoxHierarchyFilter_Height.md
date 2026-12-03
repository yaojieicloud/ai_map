# CheckBoxHierarchyFilterHeight Property

| CheckBoxHierarchyFilterHeight Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the number of lines to show in the UI list box.

            This setting only has an effect if[HasFixedHeight](P_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter_HasFixedHeight.md)istrue.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int Height { get; set; }
```

##### Property Value
Type:Int32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the value is less than one. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CheckBoxHierarchyFilter Class](T_Spotfire_Dxp_Application_Filters_CheckBoxHierarchyFilter.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)