# WorkManagerCreateDispatcherTItem Method

| WorkManagerCreateDispatcherTItem Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a work dispatcher.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkManager Class](T_Spotfire_Dxp_Framework_Threading_WorkManager.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)