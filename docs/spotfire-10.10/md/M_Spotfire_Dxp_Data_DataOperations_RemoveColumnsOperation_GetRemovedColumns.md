# RemoveColumnsOperationGetRemovedColumns Method

| RemoveColumnsOperationGetRemovedColumns Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a copy of the[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s representing the columns that are removed by this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[RemoveColumnsOperation Class](T_Spotfire_Dxp_Data_DataOperations_RemoveColumnsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)