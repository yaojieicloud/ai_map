# DataTableRefreshing Property

| DataTableRefreshing Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether the data table is refreshing.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Refreshing { get; }
```

##### Property Value
Type:BooleanThe value istrueif refreshing; otherwise,false.
## Remarks

---
Only external events are raised when this property is changed.

            Internal events are not raised.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)