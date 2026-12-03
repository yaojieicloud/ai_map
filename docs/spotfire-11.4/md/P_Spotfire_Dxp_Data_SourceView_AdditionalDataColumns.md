# SourceViewAdditionalDataColumns Property

| SourceViewAdditionalDataColumns Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the additional[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)s added to the final data table after[LastOperation](P_Spotfire_Dxp_Data_SourceView_LastOperation.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)