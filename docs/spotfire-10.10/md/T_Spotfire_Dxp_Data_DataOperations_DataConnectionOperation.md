# DataConnectionOperation Class

| DataConnectionOperation Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This source operation represents data loaded from a view in a Data Connection.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)Spotfire.Dxp.Data.DataOperationsDataConnectionOperation[Spotfire.Dxp.Data.DataOperationsDataConnectionOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOnDemandOperation.md)Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class DataConnectionOperation : DataOperation
```

The DataConnectionOperation type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanReload.md) | Checks whether the data for this operation can be reloaded.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation_CanReplaceTransformations.md) | Checks whether it is possible to replace transformations. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation_GetTransformations.md) | Gets a copy of the DataTransformations performed on the result of the DataConnectionOperation output. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [Reload](M_Spotfire_Dxp_Data_DataOperations_DataOperation_Reload.md) | Reloads the data for this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataConnectionOperation_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations performed on the result of the DataConnectionOperation output, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetOutputSignatures](M_Spotfire_Dxp_Data_DataOperations_DataOperation_TryGetOutputSignatures.md) | Tries to get the output DataColumnSignatures from this operation.(Inherited from[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md).) |
Top
## Remarks

---
See[DataConnectionOnDemandOperation](T_Spotfire_Dxp_Data_DataOperations_DataConnectionOnDemandOperation.md)for On-Demand loaded data.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)