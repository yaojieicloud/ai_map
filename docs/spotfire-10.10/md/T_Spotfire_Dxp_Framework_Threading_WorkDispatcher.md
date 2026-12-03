# WorkDispatcher Class

| WorkDispatcher Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for typed work dispatchers.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ThreadingWorkDispatcher[Spotfire.Dxp.Framework.ThreadingWorkDispatcherTItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class WorkDispatcher : IDisposable
```

The WorkDispatcher type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AutoCancel](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoCancel.md) | Gets or sets a value indicating whether worker model changes should automatically cancel added work items. The default value is true. |
|   | [AutoDisposeItems](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_AutoDisposeItems.md) | Gets or sets a value indicating whether work items should be automatically disposed. The default value is true. Manipulating this flag should be avoided whenever possible. Instead use work item handlers to make sure that work items are not disposed too early. |
|   | [IsDisposed](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_IsDisposed.md) | Gets a value indicating whether this instance has been disposed. |
|   | [MaxQueueSize](P_Spotfire_Dxp_Framework_Threading_WorkDispatcher_MaxQueueSize.md) | Gets or sets the maximum allowed number of items waiting to be dispatched. Before new items are added, items at the back of the queue will be canceled to make room. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CancelAll](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_CancelAll.md) | Cancel all work items. |
|   | [Dispose](M_Spotfire_Dxp_Framework_Threading_WorkDispatcher_Dispose.md) | Cancels all work items and frees up resources. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[Spotfire.Dxp.Framework.ThreadingWorkDispatcherTItem](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)