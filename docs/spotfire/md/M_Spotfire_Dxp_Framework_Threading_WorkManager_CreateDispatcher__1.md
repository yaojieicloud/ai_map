# WorkManagerCreateDispatcherTItem Method

| WorkManagerCreateDispatcherTItem Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a work dispatcher.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void CreateDispatcher<TItem>( WorkerFactory workerFactory, DocumentNode workerModel, out WorkDispatcher<TItem> dispatcher ) where TItem : WorkItem
```

##### Parameters
workerFactoryType:[Spotfire.Dxp.Framework.ThreadingWorkerFactory](T_Spotfire_Dxp_Framework_Threading_WorkerFactory.md)The worker factory.workerModelType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The worker model. Can benull.dispatcherType:[Spotfire.Dxp.Framework.ThreadingWorkDispatcher](T_Spotfire_Dxp_Framework_Threading_WorkDispatcher_1.md)TItemThe created dispatcher.
##### Type Parameters
TItemWorkItem type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkManager Class](T_Spotfire_Dxp_Framework_Threading_WorkManager.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)