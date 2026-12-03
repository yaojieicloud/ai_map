# DataOperationTryGetOutputSignatures Method

| DataOperationTryGetOutputSignatures Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the output[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s from this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetOutputSignatures( out IReadOnlyList<DataColumnSignature> outputSignatures )
```

##### Parameters
outputSignaturesType:System.Collections.GenericIReadOnlyList[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)If the method returnstrue, then these are the

            column signatures. (Note that zero columns is possible.)
##### Return Value
Type:Booleantrueif the column signatures are available,falseotherwise.
## Remarks

---
If the entire data table was embedded, for example, then column signatures may not be available.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)