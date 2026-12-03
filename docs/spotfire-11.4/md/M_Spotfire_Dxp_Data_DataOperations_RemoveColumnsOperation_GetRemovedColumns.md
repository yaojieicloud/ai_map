# RemoveColumnsOperationGetRemovedColumns Method

| RemoveColumnsOperationGetRemovedColumns Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a copy of the[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s representing the columns that are removed by this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[RemoveColumnsOperation Class](T_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)