# WorkManagerCreateDispatcherTItem Method

| WorkManagerCreateDispatcherTItem Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a work dispatcher.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkManager Class](T_Spotfire_Dxp_Framework_Threading_WorkManager.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)