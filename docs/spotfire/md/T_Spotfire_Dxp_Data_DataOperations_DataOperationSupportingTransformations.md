# DataOperationSupportingTransformations Class

| DataOperationSupportingTransformations Class | Spotfire 15.1 API Reference |
| --- | --- |
Utility wrapper for accessing[DataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)s 

            that may have[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.DataOperationsDataOperationSupportingTransformationsNamespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_GetTransformations.md) | Gets a copy of the DataTransformations performed by the DataOperation. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataOperationSupportingTransformations_ReplaceTransformations.md) | Replaces the current (if any) DataTransformations performed by the DataOperation, with the supplied transformations. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)