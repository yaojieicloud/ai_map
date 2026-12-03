# VirtualValueRequest Class

| VirtualValueRequest Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents the input and result for a value in a virtual column.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Framework.ThreadingWorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)Spotfire.Dxp.Data.VirtualColumnsVirtualValueRequestNamespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class VirtualValueRequest : WorkItem
```

The VirtualValueRequest type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [HasImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_HasImmutableResult.md) | Gets a value indicating whether this instance has immutable result.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [ImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_ImmutableResult.md) | Gets the immutable result.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [InputValues](P_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest_InputValues.md) | The data values to compute the result value for the current request from. These values are provided from the inputs of the virtual column identified by the external id, and more generally the properties, of this request. The values are ordered in the same order as the inputs were given in the input collection. If one of the inputs have been deleted an invalid value will occur in its place. |
|   | [IsCanceled](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsCanceled.md) | Returns true if the work item has been canceled.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md) | Returns true if the work item result is valid in the live document. This will be false if the worker model changed after the work item was added to the dispatcher.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [ModelGeneration](P_Spotfire_Dxp_Framework_Threading_WorkItem_ModelGeneration.md) | Gets the associated worker model generation. This can be used by the worker to cache information based on the worker model state. Should be avoided whenever possible. Caching should instead be handled via the caching behavior, the model key and item key functions of the worker factory.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [Properties](P_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest_Properties.md) | Gets the properties of the container that the result value is produced for. |
|   | [Tag](P_Spotfire_Dxp_Framework_Threading_WorkItem_Tag.md) | Gets or sets a tag object. The tag object can be used to associate information with the work item.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_WorkItem_Dispose.md) | Frees up resources.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [Equals](M_Spotfire_Dxp_Framework_Threading_WorkItem_Equals.md) | Determines whether the specified obj is the same instance as the current work item.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [GetHashCode](M_Spotfire_Dxp_Framework_Threading_WorkItem_GetHashCode.md) | Serves as a hash function for a particular type.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [PushResultHandlerTItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_PushResultHandler__1.md) | Adds a result handler to the top of the stack of result handlers. The handler must call ReturnItem when it is finished with the work item.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [ReadModelTModel](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReadModel__1.md) | Allows reading the associated worker model in a thread-safe way.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [ReturnItem](M_Spotfire_Dxp_Framework_Threading_WorkItem_ReturnItem.md) | Signals that a worker or result handler is finished with the work item. The method then passes the work item to the next handler in the stack.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [SetEmptyResult](M_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest_SetEmptyResult.md) | Sets the result value of this request to an empty value. |
|   | [SetImmutableResult](M_Spotfire_Dxp_Framework_Threading_WorkItem_SetImmutableResult.md) | Sets the immutable result.(Inherited from[WorkItem](T_Spotfire_Dxp_Framework_Threading_WorkItem.md).) |
|   | [SetTransientEmptyResult](M_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest_SetTransientEmptyResult.md) | Sets the result value of this request to an empty value. Unlike SetEmptyResult it will be forgotten by the cache over time enabling new requests. This method is thus intended for temporary errors such as network failures etc. |
|   | [SetValidResult](M_Spotfire_Dxp_Data_VirtualColumns_VirtualValueRequest_SetValidResult.md) | Sets the result value of this request to a valid value. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)