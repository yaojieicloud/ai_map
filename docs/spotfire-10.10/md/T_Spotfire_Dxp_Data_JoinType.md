# JoinType Enumeration

| JoinType Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Describes which join type that should be used when joining 
            two tables into a new table. 
            This is used in the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)class to specify how
            the join should be performed.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(12, 0)] public enum JoinType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | InnerJoin | 0 | An inner join will produce the intersection between the two tables. |
|   | LeftOuterJoin | 1 | A left outer join will preserve all rows from the left view and filter out all non matching rows from the right view. |
|   | RightOuterJoin | 2 | A right outer join will preserve all rows from the right tables and filter out all non matching rows from the left tables. |
|   | FullOuterJoin | 3 | A full outer join combines the results of both left and right outer joins. |
|   | LeftSingleMatchJoin | 4 | Similar to a left outer join but in case of duplicate matches, only one of the right rows are selected. It is undefined which row that gets selected. |
|   | RightSingleMatchJoin | 5 | Similar to a right outer join but in case of duplicate matches, only one of the left rows are selected. It is undefined which row that gets selected. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)