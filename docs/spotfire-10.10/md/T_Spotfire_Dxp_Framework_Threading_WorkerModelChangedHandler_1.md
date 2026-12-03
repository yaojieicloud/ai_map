# WorkerModelChangedHandlerTItem Delegate

| WorkerModelChangedHandlerTItem Delegate | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Delegate for handling worker model changed events.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)