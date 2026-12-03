# DataColumnType Enumeration

| DataColumnType Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Enum for[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)categories. TheDataColumnTypefor an[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)can be retrieved from the[ColumnType](P_Spotfire_Dxp_Data_DataColumnProperties_ColumnType.md)property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)