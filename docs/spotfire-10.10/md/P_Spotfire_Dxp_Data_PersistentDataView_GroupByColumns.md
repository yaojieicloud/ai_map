# PersistentDataViewGroupByColumns Property

| PersistentDataViewGroupByColumns Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets columns which are grouped by. The list may

            be empty. The columns has to be part of the baseTable/>.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IList<DataColumn> GroupByColumns { get; set; }
```

##### Property Value
Type:IList[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the group by columns are not part of the table. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PersistentDataView Class](T_Spotfire_Dxp_Data_PersistentDataView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)