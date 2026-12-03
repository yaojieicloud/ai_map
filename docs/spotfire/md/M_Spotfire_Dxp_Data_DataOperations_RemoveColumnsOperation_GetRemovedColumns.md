# RemoveColumnsOperationGetRemovedColumns Method

| RemoveColumnsOperationGetRemovedColumns Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a copy of the[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s representing the columns that are removed by this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataColumnSignature> GetRemovedColumns()
```

##### Return Value
Type:IList[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A list of[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s.
## Remarks

---
Due to linked data, some columns in the returned list may not exist in[OriginalData](P_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation_OriginalData.md)anymore.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[RemoveColumnsOperation Class](T_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)