# ThreadingModelCreateDedicatedThreadingModel Method

| ThreadingModelCreateDedicatedThreadingModel Method | Spotfire 15.1 API Reference |
| --- | --- |
Specifies that each worker instance should be initialized, run and disposed 

            on a dedicated thread.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static ThreadingModel CreateDedicatedThreadingModel( int maxNumberOfThreads )
```

##### Parameters
maxNumberOfThreadsType:SystemInt32The maximal number of dedicated threads
##### Return Value
Type:[ThreadingModel](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ThreadingModel Class](T_Spotfire_Dxp_Framework_Threading_ThreadingModel.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)