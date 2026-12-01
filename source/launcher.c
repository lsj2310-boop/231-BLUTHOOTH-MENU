__declspec(dllimport) void * __stdcall ShellExecuteW(void*,const wchar_t*,const wchar_t*,const wchar_t*,const wchar_t*,int);
__declspec(dllimport) void __stdcall ExitProcess(unsigned int);
void mainCRTStartup(void) { void *r=ShellExecuteW(0,L"open",L"ms-settings:connecteddevices",0,0,1); ExitProcess((unsigned long long)r<=32 ? 1:0); }
