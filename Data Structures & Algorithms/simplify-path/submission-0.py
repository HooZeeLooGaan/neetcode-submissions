class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        folders = path.split('/')
        print(folders)
        for folder in folders:
            if folder == "" or folder == ".":
                continue
            
            folder = folder.strip('/')
            if folder == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(folder)

            # match folder:
            #     case '..':
            #         if stack:
            #             stack.pop()
            #     case _:
            #         stack.append(folder)

        result_path = ""
        for folder in stack:
            result_path += "/" + folder 

        return result_path if len(result_path) > 0 else "/"



        # for ch in path:
        #     match ch:
        #         case '/':
        #             if stack[-1] !== '/':
        #                 stack.append('/')
        #         case '.':
        #             if 
                    