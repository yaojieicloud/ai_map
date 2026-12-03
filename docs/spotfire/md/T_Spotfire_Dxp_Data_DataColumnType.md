# DataColumnType Enumeration

| DataColumnType Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Enum for[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)categories. TheDataColumnTypefor an[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)can be retrieved from the[ColumnType](P_Spotfire_Dxp_Data_DataColumnProperties_ColumnType.md)property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[PersistenceVersionAttribute(2, 0)] public enum DataColumnType
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | No column types. |
|   | Imported | 1 | An[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)imported from an external data source. |
|   | Calculated | 2 | An[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)defined by a simple expression. |
|   | Binned | 4 | An[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)created by binning another column. |
|   | Frozen | 8 | A frozen calculated or binned[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md). |
|   | Result | 16 | A[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)created by application of a tool. |
|   | Tags | 32 | An annotation[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)defined by the user. |
|   | Mask | 64 | A mask[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)defined by the user. |
|   | Hierarchy | 128 | A hierarchy[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)defined by the user. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)