# SourceViewAdditionalDataColumns Property

| SourceViewAdditionalDataColumns Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the additional[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)s added to the final data table after[LastOperation](P_Spotfire_Dxp_Data_SourceView_LastOperation.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IReadOnlyList<DataColumn> AdditionalDataColumns { get; }
```

##### Property Value
Type:IReadOnlyList[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)
## Remarks

---
Examples of such columns include those where the[ColumnType](P_Spotfire_Dxp_Data_DataColumnProperties_ColumnType.md)property in[Properties](P_Spotfire_Dxp_Data_DataColumn_Properties.md)is[Calculated](T_Spotfire_Dxp_Data_DataColumnType.md),[Hierarchy](T_Spotfire_Dxp_Data_DataColumnType.md), and[Tags](T_Spotfire_Dxp_Data_DataColumnType.md).
Additional columns are recomputed when DataOperations in the structure are altered.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)