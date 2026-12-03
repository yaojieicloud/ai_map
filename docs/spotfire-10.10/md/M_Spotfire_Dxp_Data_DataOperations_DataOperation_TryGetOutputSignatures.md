# DataOperationTryGetOutputSignatures Method

| DataOperationTryGetOutputSignatures Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the output[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)s from this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)