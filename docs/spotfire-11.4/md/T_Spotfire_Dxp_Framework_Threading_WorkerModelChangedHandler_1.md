# WorkerModelChangedHandlerTItem Delegate

| WorkerModelChangedHandlerTItem Delegate | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Delegate for handling worker model changed events.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)