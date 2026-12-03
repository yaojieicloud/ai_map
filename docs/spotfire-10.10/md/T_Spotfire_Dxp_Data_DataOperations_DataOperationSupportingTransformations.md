# DataOperationSupportingTransformations Class

| DataOperationSupportingTransformations Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Utility wrapper for accessing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s 

            that may have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataOperationsDataOperationSupportingTransformationsNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataOperationSupportingTransformations
```

The DataOperationSupportingTransformations type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataOperation](P_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_DataOperation.md) | Gets the underlying DataOperation. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_CanReplaceTransformations.md) | Checks whether it is possible to replace transformations by calling ReplaceTransformations(IEnumerableDataTransformation). |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_GetTransformations.md) | Gets a copy of the DataTransformations performed by the DataOperation. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations performed by the DataOperation, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)