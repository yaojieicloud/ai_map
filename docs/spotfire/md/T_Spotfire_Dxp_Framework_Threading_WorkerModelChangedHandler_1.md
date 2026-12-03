# WorkerModelChangedHandlerTItem Delegate

| WorkerModelChangedHandlerTItem Delegate | Spotfire 15.1 API Reference |
| --- | --- |
Delegate for handling worker model changed events.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public delegate void WorkerModelChangedHandler<TItem>( WorkDispatcher<TItem> workDispatcher, DocumentNode workerModel ) where TItem : WorkItem
```

##### Parameters
workDispatcherType:[Spotfire.Dxp.Framework.ThreadingWorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)TItemThe work dispatcher that caused the event.workerModelType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The document node that changed.
##### Type Parameters
TItemThe type of the work item.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)